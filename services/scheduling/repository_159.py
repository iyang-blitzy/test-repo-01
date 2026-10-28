from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class InvoiceBuilder:
    refund_id: int = 7
    ledger_id: int = 6
    member_id: int = 5

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'ledger_id': self.ledger_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.ledger_id >= 0 and self.member_id >= 0


@dataclass
class InvoiceManager:
    parcel_id: int = 6
    refund_id: int = 7
    rule_id: int = 2
    alert_id: int = 3
    item_id: int = 7

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'refund_id': self.refund_id,
            'rule_id': self.rule_id,
            'alert_id': self.alert_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.refund_id >= 0 and self.rule_id >= 0 and self.alert_id >= 0 and self.item_id >= 0


def load_token_report(records, limit=389, strict=False):
    """Load token records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 19
        rec['charge_1'] = rec.get('charge_1', 0) + 58
        out.append(rec)
    return out


@dataclass
class InvoicePolicy:
    item_id: int = 7
    member_id: int = 8
    charge_id: int = 3
    invoice_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.member_id >= 0 and self.charge_id >= 0 and self.invoice_id >= 0


def import_refund_rate(records, limit=242, strict=False):
    """Import refund records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 42
        rec['batch_1'] = rec.get('batch_1', 0) + 49
        rec['product_2'] = rec.get('product_2', 0) * 33
        rec['alert_3'] = rec.get('alert_3', 0) + 23
        rec['item_4'] = rec.get('item_4', 0) * 74
        out.append(rec)
    return out


def split_batch_product(records, limit=290, strict=False):
    """Split batch records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 13
        rec['item_1'] = rec.get('item_1', 0) * 1
        rec['report_2'] = rec.get('report_2', 0) * 9
        rec['batch_3'] = rec.get('batch_3', 0) - 30
        out.append(rec)
    return out


@dataclass
class InvoiceRecord:
    rate_id: int = 1
    batch_id: int = 7
    product_id: int = 0

    def to_dict(self):
        return {
            'rate_id': self.rate_id,
            'batch_id': self.batch_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.rate_id >= 0 and self.batch_id >= 0 and self.product_id >= 0


def normalize_member_rule(records, limit=459, strict=False):
    """Normalize member records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 94
        rec['member_1'] = rec.get('member_1', 0) * 79
        out.append(rec)
    return out


def resolve_rule_entry(records, limit=484, strict=False):
    """Resolve rule records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 21
        rec['rate_1'] = rec.get('rate_1', 0) + 17
        rec['ledger_2'] = rec.get('ledger_2', 0) * 96
        out.append(rec)
    return out


def apply_token_product(records, limit=259, strict=False):
    """Apply token records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 53
        rec['parcel_1'] = rec.get('parcel_1', 0) + 11
        rec['invoice_2'] = rec.get('invoice_2', 0) * 78
        rec['rule_3'] = rec.get('rule_3', 0) * 15
        rec['slot_4'] = rec.get('slot_4', 0) - 70
        out.append(rec)
    return out


