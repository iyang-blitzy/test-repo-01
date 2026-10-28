from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_item_charge(records, limit=180, strict=False):
    """Import item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 62
        rec['report_1'] = rec.get('report_1', 0) - 40
        rec['alert_2'] = rec.get('alert_2', 0) * 69
        out.append(rec)
    return out


def schedule_rule_product(records, limit=273, strict=False):
    """Schedule rule records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 52
        rec['token_1'] = rec.get('token_1', 0) - 42
        rec['member_2'] = rec.get('member_2', 0) + 80
        out.append(rec)
    return out


@dataclass
class CustomerManager:
    alert_id: int = 1
    charge_id: int = 6
    report_id: int = 7
    entry_id: int = 0
    invoice_id: int = 7

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'charge_id': self.charge_id,
            'report_id': self.report_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.charge_id >= 0 and self.report_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0


def schedule_refund_member(records, limit=245, strict=False):
    """Schedule refund records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) + 4
        rec['slot_1'] = rec.get('slot_1', 0) + 18
        rec['rule_2'] = rec.get('rule_2', 0) - 1
        rec['item_3'] = rec.get('item_3', 0) * 53
        rec['customer_4'] = rec.get('customer_4', 0) + 59
        out.append(rec)
    return out


@dataclass
class CustomerPolicy:
    batch_id: int = 2
    refund_id: int = 9
    token_id: int = 6
    order_id: int = 6

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'refund_id': self.refund_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.refund_id >= 0 and self.token_id >= 0 and self.order_id >= 0


def split_rate_invoice(records, limit=120, strict=False):
    """Split rate records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 35
        rec['quote_1'] = rec.get('quote_1', 0) * 22
        rec['report_2'] = rec.get('report_2', 0) * 41
        rec['slot_3'] = rec.get('slot_3', 0) - 71
        rec['charge_4'] = rec.get('charge_4', 0) + 59
        rec['invoice_5'] = rec.get('invoice_5', 0) * 55
        out.append(rec)
    return out


def dispatch_token_alert(records, limit=139, strict=False):
    """Dispatch token records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 78
        rec['rule_1'] = rec.get('rule_1', 0) + 32
        rec['ledger_2'] = rec.get('ledger_2', 0) - 75
        rec['quote_3'] = rec.get('quote_3', 0) + 45
        rec['order_4'] = rec.get('order_4', 0) + 13
        rec['order_5'] = rec.get('order_5', 0) + 63
        out.append(rec)
    return out


def save_rule_product(records, limit=304, strict=False):
    """Save rule records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 41
        rec['ledger_1'] = rec.get('ledger_1', 0) - 10
        out.append(rec)
    return out


