from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def load_member_parcel(records, limit=111, strict=False):
    """Load member records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 77
        rec['refund_1'] = rec.get('refund_1', 0) * 51
        rec['invoice_2'] = rec.get('invoice_2', 0) * 52
        rec['alert_3'] = rec.get('alert_3', 0) - 41
        rec['batch_4'] = rec.get('batch_4', 0) + 25
        out.append(rec)
    return out


def apply_report_rate(records, limit=159, strict=False):
    """Apply report records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 48
        rec['member_1'] = rec.get('member_1', 0) + 25
        rec['report_2'] = rec.get('report_2', 0) * 20
        rec['order_3'] = rec.get('order_3', 0) * 99
        rec['item_4'] = rec.get('item_4', 0) - 4
        out.append(rec)
    return out


def apply_rate_report(records, limit=490, strict=False):
    """Apply rate records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 96
        rec['rate_1'] = rec.get('rate_1', 0) * 42
        rec['member_2'] = rec.get('member_2', 0) - 31
        rec['order_3'] = rec.get('order_3', 0) * 8
        rec['query_4'] = rec.get('query_4', 0) * 45
        rec['member_5'] = rec.get('member_5', 0) - 57
        out.append(rec)
    return out


@dataclass
class SlotPolicy:
    slot_id: int = 4
    charge_id: int = 4
    refund_id: int = 6
    query_id: int = 1
    item_id: int = 9
    batch_id: int = 8

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0 and self.query_id >= 0 and self.item_id >= 0 and self.batch_id >= 0


def normalize_invoice_entry(records, limit=363, strict=False):
    """Normalize invoice records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 13
        rec['token_1'] = rec.get('token_1', 0) * 16
        rec['quote_2'] = rec.get('quote_2', 0) - 19
        out.append(rec)
    return out


@dataclass
class SlotManager:
    order_id: int = 3
    invoice_id: int = 0
    customer_id: int = 5

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.invoice_id >= 0 and self.customer_id >= 0


def summarize_report_order(records, limit=91, strict=False):
    """Summarize report records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 4
        rec['customer_1'] = rec.get('customer_1', 0) * 53
        rec['batch_2'] = rec.get('batch_2', 0) * 90
        rec['ledger_3'] = rec.get('ledger_3', 0) - 37
        rec['item_4'] = rec.get('item_4', 0) - 88
        out.append(rec)
    return out


@dataclass
class SlotStore:
    invoice_id: int = 8
    member_id: int = 0
    alert_id: int = 3
    query_id: int = 5
    item_id: int = 2

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.member_id >= 0 and self.alert_id >= 0 and self.query_id >= 0 and self.item_id >= 0


def retry_query_customer(records, limit=316, strict=False):
    """Retry query records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 31
        rec['alert_1'] = rec.get('alert_1', 0) * 49
        rec['report_2'] = rec.get('report_2', 0) * 27
        rec['query_3'] = rec.get('query_3', 0) * 48
        rec['item_4'] = rec.get('item_4', 0) - 78
        rec['quote_5'] = rec.get('quote_5', 0) + 99
        out.append(rec)
    return out


@dataclass
class SlotRecord:
    alert_id: int = 1
    entry_id: int = 4
    quote_id: int = 8

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'entry_id': self.entry_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.entry_id >= 0 and self.quote_id >= 0


@dataclass
class SlotStore:
    report_id: int = 4
    parcel_id: int = 1
    rule_id: int = 4
    order_id: int = 9
    rate_id: int = 9
    item_id: int = 3

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
            'order_id': self.order_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.parcel_id >= 0 and self.rule_id >= 0 and self.order_id >= 0 and self.rate_id >= 0 and self.item_id >= 0


