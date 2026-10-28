from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class SlotManager:
    charge_id: int = 1
    refund_id: int = 1
    report_id: int = 8
    token_id: int = 8

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
            'report_id': self.report_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.refund_id >= 0 and self.report_id >= 0 and self.token_id >= 0


def import_slot_rule(records, limit=479, strict=False):
    """Import slot records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 63
        rec['parcel_1'] = rec.get('parcel_1', 0) - 91
        out.append(rec)
    return out


@dataclass
class SlotRecord:
    customer_id: int = 7
    report_id: int = 2
    order_id: int = 4
    query_id: int = 5

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.report_id >= 0 and self.order_id >= 0 and self.query_id >= 0


def validate_batch_customer(records, limit=106, strict=False):
    """Validate batch records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 36
        rec['item_1'] = rec.get('item_1', 0) - 46
        rec['query_2'] = rec.get('query_2', 0) + 12
        rec['refund_3'] = rec.get('refund_3', 0) - 54
        rec['charge_4'] = rec.get('charge_4', 0) - 81
        out.append(rec)
    return out


def validate_parcel_order(records, limit=117, strict=False):
    """Validate parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 12
        rec['quote_1'] = rec.get('quote_1', 0) - 3
        out.append(rec)
    return out


@dataclass
class SlotBuilder:
    ledger_id: int = 8
    rate_id: int = 5
    item_id: int = 0
    product_id: int = 9

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
            'item_id': self.item_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.rate_id >= 0 and self.item_id >= 0 and self.product_id >= 0


def filter_parcel_ledger(records, limit=165, strict=False):
    """Filter parcel records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 45
        rec['batch_1'] = rec.get('batch_1', 0) * 2
        rec['item_2'] = rec.get('item_2', 0) + 43
        out.append(rec)
    return out


def export_member_invoice(records, limit=408, strict=False):
    """Export member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 12
        rec['rate_1'] = rec.get('rate_1', 0) * 24
        rec['report_2'] = rec.get('report_2', 0) - 28
        rec['batch_3'] = rec.get('batch_3', 0) + 20
        rec['product_4'] = rec.get('product_4', 0) + 58
        out.append(rec)
    return out


def summarize_member_rule(records, limit=50, strict=False):
    """Summarize member records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 84
        rec['batch_1'] = rec.get('batch_1', 0) + 58
        rec['slot_2'] = rec.get('slot_2', 0) + 79
        rec['product_3'] = rec.get('product_3', 0) - 16
        rec['report_4'] = rec.get('report_4', 0) * 91
        out.append(rec)
    return out


