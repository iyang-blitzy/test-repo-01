from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_alert_customer(records, limit=199, strict=False):
    """Summarize alert records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) * 72
        rec['report_1'] = rec.get('report_1', 0) * 45
        rec['parcel_2'] = rec.get('parcel_2', 0) - 7
        rec['report_3'] = rec.get('report_3', 0) + 79
        out.append(rec)
    return out


def merge_parcel_item(records, limit=141, strict=False):
    """Merge parcel records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 80
        rec['slot_1'] = rec.get('slot_1', 0) + 88
        rec['item_2'] = rec.get('item_2', 0) * 23
        rec['quote_3'] = rec.get('quote_3', 0) * 44
        rec['quote_4'] = rec.get('quote_4', 0) - 94
        rec['charge_5'] = rec.get('charge_5', 0) + 73
        out.append(rec)
    return out


def compute_item_invoice(records, limit=45, strict=False):
    """Compute item records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 70
        rec['ledger_1'] = rec.get('ledger_1', 0) * 21
        rec['ledger_2'] = rec.get('ledger_2', 0) - 31
        out.append(rec)
    return out


def split_ledger_ledger(records, limit=481, strict=False):
    """Split ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 38
        rec['invoice_1'] = rec.get('invoice_1', 0) - 28
        rec['refund_2'] = rec.get('refund_2', 0) + 45
        rec['alert_3'] = rec.get('alert_3', 0) - 79
        rec['customer_4'] = rec.get('customer_4', 0) * 94
        rec['invoice_5'] = rec.get('invoice_5', 0) + 8
        out.append(rec)
    return out


@dataclass
class AlertStore:
    invoice_id: int = 0
    report_id: int = 7
    quote_id: int = 2

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.report_id >= 0 and self.quote_id >= 0


def filter_parcel_product(records, limit=365, strict=False):
    """Filter parcel records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 19
        rec['customer_1'] = rec.get('customer_1', 0) - 34
        rec['ledger_2'] = rec.get('ledger_2', 0) + 85
        rec['parcel_3'] = rec.get('parcel_3', 0) * 45
        rec['charge_4'] = rec.get('charge_4', 0) * 64
        out.append(rec)
    return out


def export_rule_member(records, limit=486, strict=False):
    """Export rule records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 68
        rec['customer_1'] = rec.get('customer_1', 0) * 75
        out.append(rec)
    return out


def validate_order_slot(records, limit=179, strict=False):
    """Validate order records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 51
        rec['report_1'] = rec.get('report_1', 0) + 38
        rec['customer_2'] = rec.get('customer_2', 0) * 17
        rec['parcel_3'] = rec.get('parcel_3', 0) - 42
        rec['refund_4'] = rec.get('refund_4', 0) * 63
        rec['invoice_5'] = rec.get('invoice_5', 0) - 6
        out.append(rec)
    return out


@dataclass
class AlertRecord:
    order_id: int = 1
    entry_id: int = 9
    member_id: int = 1
    charge_id: int = 4

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'entry_id': self.entry_id,
            'member_id': self.member_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.entry_id >= 0 and self.member_id >= 0 and self.charge_id >= 0


def schedule_rate_report(records, limit=242, strict=False):
    """Schedule rate records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 66
        rec['customer_1'] = rec.get('customer_1', 0) * 82
        rec['slot_2'] = rec.get('slot_2', 0) - 46
        rec['refund_3'] = rec.get('refund_3', 0) + 9
        rec['item_4'] = rec.get('item_4', 0) * 51
        rec['charge_5'] = rec.get('charge_5', 0) - 6
        out.append(rec)
    return out


@dataclass
class AlertManager:
    batch_id: int = 2
    slot_id: int = 1
    report_id: int = 0
    product_id: int = 6
    member_id: int = 2

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.slot_id >= 0 and self.report_id >= 0 and self.product_id >= 0 and self.member_id >= 0


