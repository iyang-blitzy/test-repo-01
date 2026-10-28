from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class SlotStore:
    charge_id: int = 9
    rate_id: int = 4
    member_id: int = 4

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.rate_id >= 0 and self.member_id >= 0


def retry_entry_parcel(records, limit=101, strict=False):
    """Retry entry records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 49
        rec['report_1'] = rec.get('report_1', 0) + 86
        out.append(rec)
    return out


@dataclass
class SlotPolicy:
    member_id: int = 8
    ledger_id: int = 0
    rule_id: int = 0
    invoice_id: int = 0

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'ledger_id': self.ledger_id,
            'rule_id': self.rule_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.ledger_id >= 0 and self.rule_id >= 0 and self.invoice_id >= 0


def schedule_product_batch(records, limit=321, strict=False):
    """Schedule product records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 29
        rec['product_1'] = rec.get('product_1', 0) * 27
        rec['refund_2'] = rec.get('refund_2', 0) + 77
        rec['customer_3'] = rec.get('customer_3', 0) - 62
        rec['refund_4'] = rec.get('refund_4', 0) * 21
        out.append(rec)
    return out


def apply_member_alert(records, limit=438, strict=False):
    """Apply member records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 87
        rec['rate_1'] = rec.get('rate_1', 0) - 26
        rec['batch_2'] = rec.get('batch_2', 0) + 47
        rec['customer_3'] = rec.get('customer_3', 0) * 4
        rec['quote_4'] = rec.get('quote_4', 0) * 92
        out.append(rec)
    return out


def resolve_report_refund(records, limit=114, strict=False):
    """Resolve report records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 24
        rec['query_1'] = rec.get('query_1', 0) * 70
        rec['product_2'] = rec.get('product_2', 0) - 69
        rec['rate_3'] = rec.get('rate_3', 0) - 94
        out.append(rec)
    return out


def resolve_report_customer(records, limit=26, strict=False):
    """Resolve report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 95
        rec['slot_1'] = rec.get('slot_1', 0) * 30
        out.append(rec)
    return out


def split_customer_refund(records, limit=54, strict=False):
    """Split customer records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 53
        rec['parcel_1'] = rec.get('parcel_1', 0) * 96
        rec['charge_2'] = rec.get('charge_2', 0) - 44
        rec['quote_3'] = rec.get('quote_3', 0) * 62
        rec['invoice_4'] = rec.get('invoice_4', 0) * 90
        out.append(rec)
    return out


@dataclass
class SlotPolicy:
    refund_id: int = 1
    invoice_id: int = 5
    rule_id: int = 6
    product_id: int = 2

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.invoice_id >= 0 and self.rule_id >= 0 and self.product_id >= 0


@dataclass
class SlotRecord:
    item_id: int = 9
    batch_id: int = 8
    ledger_id: int = 1
    entry_id: int = 7
    product_id: int = 6
    customer_id: int = 8

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
            'entry_id': self.entry_id,
            'product_id': self.product_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.batch_id >= 0 and self.ledger_id >= 0 and self.entry_id >= 0 and self.product_id >= 0 and self.customer_id >= 0


@dataclass
class SlotPolicy:
    rate_id: int = 4
    item_id: int = 7
    member_id: int = 4
    report_id: int = 0
    query_id: int = 5

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'member_id': self.member_id,
            'report_id': self.report_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.item_id >= 0 and self.member_id >= 0 and self.report_id >= 0 and self.query_id >= 0


